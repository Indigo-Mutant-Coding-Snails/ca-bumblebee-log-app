# =====================================================================
#
# RUN 9 - MISSION 14 SEEDS OF RENEWAL
#
# Team #75593, BIOGLOW season
# =====================================================================

from robot_setup import *           # the robot: motors, sensors, constants
from moves import *                 # the actions: straight, turn, squaring, timers

from pybricks.tools import wait, multitask, run_task   # pausing, and doing two things at once

RUN_VERSION = "2026-12-07"       # change this whenever you edit this file

WIGGLE_MM = 20                      # how far each wiggle moves back, in mm
WIGGLE_COUNT = 3                    # how many times it wiggles back and forth


# --- WHICH MISSIONS DOES THIS RUN SOLVE? ---
# M14 : Seeds of Renewal (10 pts for each of the 4 seeds)
# Points if everything works: 40 pts


# --- STARTING POSITION ---
#   Facing: WEST
#   Launch area: Right
#   Lined up against: Back face of robot lines up against the second
#   thick line from the right. The wheels on the left side of the attachment
#   touch the bottom wall of the board.
#   Left attachment starts: The door of the dumper is all the way out, closing
#   the bottom of the dumper and holding the seeds.
#   Right attachment starts: None. Both gears are connected to the dumper's door.
#
# After dumping the seeds, the robot drives back to the right launch area
# and closes the door. The timer stops only then, so the run time includes
# coming home and getting ready for the next launch.


def execute_run():
    """Dumps all the seeds collected in previous runs into Mission 14 after making
    an opening in the replantation station by spreading the criss cross beams"""

    print_run_header("Run 9 — Mission 14 - KAVISH (" + RUN_VERSION + ")")   # which robot, which run, which version
    start_timer()                             # start the stopwatch

    reset_heading()                           # facing West at launch: call it 0

    # Step 1: Drive up to mission 14, so that the attachment passively spreads
    # the beams to make an opening below the dumper.
    straight(distance_mm=305, heading=0, mode=PRECISE)    # PRECISE = 300 mm/s, steers to face 0 the whole way

    # Step 2: Open the dumper door to drop seeds into the replantation station
    # The door's full travel, end to end, is 455 degrees (measured with
    # measure_attachment.py). A fixed 440 degrees at full strength, the same
    # as closing, opens it nearly all the way and stops just short of the
    # end. Much quicker than pushing at part strength until it stalls.
    async def pull_both_rack_and_pinions():
        await multitask(
            right_attachment_motor.run_angle(speed=1000, rotation_angle=440, then=Stop.COAST),   # open the door 440 degrees
            left_attachment_motor.run_angle(speed=1000, rotation_angle=-440, then=Stop.COAST)
        )
    run_task(pull_both_rack_and_pinions())

    # Step 3: Wiggle the dumper to release any stuck seeds
    # Wiggle back and forth, ending where it started. Fewer or smaller
    # wiggles are quicker: test which still drops the seeds.
    for wiggle in range(WIGGLE_COUNT):
        straight(distance_mm=-WIGGLE_MM, acceleration=2000)    # back, sharp: 450 mm/s, 2000 mm/s/s
        straight(distance_mm=WIGGLE_MM, acceleration=2000)     # forward again, sharp

    # Step 4: Drive back to right launch area
    straight(distance_mm=-300, mode=FAST, then=Stop.HOLD)    # FAST = 540 mm/s, 2000 mm/s/s — full speed home, then stop

    # Step 5: Close the dumper door again, ready for the next time
    # A fixed 440 degrees, a little less than the full 455: the racks do
    # not stall at the closed end, so run_until_stalled() never stopped.
    async def release_both_rack_and_pinions():
        await multitask(
            right_attachment_motor.run_angle(speed=800, rotation_angle=-440, then=Stop.COAST),   # close the door 440 degrees
            left_attachment_motor.run_angle(speed=800, rotation_angle=440, then=Stop.COAST)
        )
    run_task(release_both_rack_and_pinions())

    stop_timer()                              # print how long the run took


# --- TEST THIS RUN BY ITSELF ---
# When you press Run in Pybricks with THIS file open, the lines below
# start your run straight away, without going through the menu.
# The match menu (main.py) settles the gyro before every run and
# tidies up after it, so we do the same here. Debug messages are
# switched on too, so you see them while you test.
if __name__ == "__main__":
    import moves                              # the moves module itself, not a copy
    moves.DEBUG_PRINTS = True                 # launched on its own: show debug messages
    wait_until_ready()                        # let the gyro settle before moving
    try:
        execute_run()                         # go
    finally:                                  # even if the run crashed:
        reset_defaults()                      # normal driving settings back
        reset_attachment_limits()             # normal arm limits back